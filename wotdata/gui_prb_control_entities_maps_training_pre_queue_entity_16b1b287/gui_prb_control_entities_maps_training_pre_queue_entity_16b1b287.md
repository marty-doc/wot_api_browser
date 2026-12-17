# gui.prb_control.entities.maps_training.pre_queue.entity runtime API

- Module: gui.prb_control.entities.maps_training.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:30Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.maps_training.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "IMapsTrainingController", 
    "LOG_DEBUG", 
    "MapsTrainingActionsValidator", 
    "MapsTrainingEntity", 
    "MapsTrainingEntryPoint", 
    "MapsTrainingPermissions", 
    "MapsTrainingQueueCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "dependency", 
    "g_eventDispatcher", 
    "prequeue_storage_getter"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController"
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/actions_validator.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/actions_validator.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/actions_validator.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/actions_validator.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "getPermissions", 
    "init", 
    "leave", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/permissions.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

### gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult"
}

### gui.prb_control.entities.maps_training.pre_queue.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.prb_control.entities.maps_training.pre_queue.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.maps_training.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.reset (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_PROPERTY → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_PROPERTY → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — DECLARES_PROPERTY → gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.init (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.MapsTrainingQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.maps_training.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.maps_training.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:30Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 99 relationships.
