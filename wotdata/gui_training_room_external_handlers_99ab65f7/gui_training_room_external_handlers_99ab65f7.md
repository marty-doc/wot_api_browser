# gui.training_room_external_handlers runtime API

- Module: gui.training_room_external_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:19Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.training_room_external_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RegularVehiclesWatcher", 
    "TrainingRoomBaseHandler", 
    "absolute_import", 
    "collectTrainingRoomExternalHandlers", 
    "g_eventDispatcher", 
    "getAllTrainingRoomHandlers", 
    "getTrainingRoomHandler"
  ]
}

### gui.training_room_external_handlers.RegularVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getAdditionalInfo", 
    "getArenaData", 
    "getArenaFilter", 
    "getClientMessageData", 
    "getIcon", 
    "getMaxPlayersInTeam", 
    "getObserverValidator", 
    "getPrebattleLimits", 
    "getPrebattlePropertyChecker", 
    "getVehicleWatcherType", 
    "isEnabledForGuiTypeName", 
    "playerReadyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getClientMessageData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getMaxPlayersInTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getObserverValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattleLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattlePropertyChecker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.getVehicleWatcherType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.isEnabledForGuiTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.TrainingRoomBaseHandler.playerReadyHandler

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.training_room_external_handlers.TrainingRoomBaseHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.collectTrainingRoomExternalHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.g_eventDispatcher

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

### gui.training_room_external_handlers.getAllTrainingRoomHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.training_room_external_handlers.getTrainingRoomHandler

- Kind: function
- Signature: (guiType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 52, 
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

- gui.training_room_external_handlers.RegularVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getAdditionalInfo (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaData (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaFilter (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getClientMessageData (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getIcon (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getMaxPlayersInTeam (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getObserverValidator (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattleLimits (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattlePropertyChecker (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.getVehicleWatcherType (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.isEnabledForGuiTypeName (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — DECLARES_METHOD → gui.training_room_external_handlers.TrainingRoomBaseHandler.playerReadyHandler (Runtime class dictionary)
- gui.training_room_external_handlers.TrainingRoomBaseHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.training_room_external_handlers — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:19Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 15 relationships.
