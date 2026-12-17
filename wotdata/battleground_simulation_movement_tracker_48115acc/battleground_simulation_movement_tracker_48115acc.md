# battleground.simulation_movement_tracker runtime API

- Module: battleground.simulation_movement_tracker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:44Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### battleground.simulation_movement_tracker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "ShotMapData", 
    "SimulationMovementData", 
    "SimulationMovementTracker", 
    "_logger", 
    "absolute_import", 
    "decodeGunAngles", 
    "deque", 
    "division", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "itertools", 
    "logging", 
    "namedtuple"
  ]
}

### battleground.simulation_movement_tracker.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### battleground.simulation_movement_tracker.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulation_movement_tracker.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### battleground.simulation_movement_tracker.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulation_movement_tracker.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulation_movement_tracker.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.ShotMapData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShotMapData(dataID, lastDuration)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dataID", 
    "lastDuration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.simulation_movement_tracker.ShotMapData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData", 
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

### battleground.simulation_movement_tracker.ShotMapData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShotMapData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData", 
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

### battleground.simulation_movement_tracker.ShotMapData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShotMapData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData", 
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

### battleground.simulation_movement_tracker.ShotMapData.dataID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

### battleground.simulation_movement_tracker.ShotMapData.lastDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

### battleground.simulation_movement_tracker.SimulationMovementData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SimulationMovementData(duration, position, direction, turretYaw, gunPitch, trackState)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "duration", 
    "gunPitch", 
    "position", 
    "trackState", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.simulation_movement_tracker.SimulationMovementData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData", 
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

### battleground.simulation_movement_tracker.SimulationMovementData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SimulationMovementData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData", 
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

### battleground.simulation_movement_tracker.SimulationMovementData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SimulationMovementData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData", 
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

### battleground.simulation_movement_tracker.SimulationMovementData.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

### battleground.simulation_movement_tracker.SimulationMovementData.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

### battleground.simulation_movement_tracker.SimulationMovementData.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

### battleground.simulation_movement_tracker.SimulationMovementData.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

### battleground.simulation_movement_tracker.SimulationMovementData.trackState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

### battleground.simulation_movement_tracker.SimulationMovementData.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

### battleground.simulation_movement_tracker.SimulationMovementTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_SimulationMovementTracker__MAX_TIME_TILL_DEATH", 
    "_SimulationMovementTracker__PENDING_SHOT_ID", 
    "_SimulationMovementTracker__cleanupSnapshots", 
    "_SimulationMovementTracker__getGunAngles", 
    "_SimulationMovementTracker__makeSnapshotID", 
    "_SimulationMovementTracker__onArenaPeriodChange", 
    "_SimulationMovementTracker__onTracerReceived", 
    "_SimulationMovementTracker__tick", 
    "clearSnapshot", 
    "create", 
    "destroy", 
    "getData", 
    "getSnapshot", 
    "saveSnapshot", 
    "setPendingShotID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__getGunAngles

- Kind: method
- Signature: (veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "veh"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID

- Kind: method
- Signature: (shotID, isKill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength", 
      "periodAdditionalInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.clearSnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.getData

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.getSnapshot

- Kind: method
- Signature: (self, shotID, isKill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.saveSnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.setPendingShotID

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.SimulationMovementTracker.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker._logger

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

### battleground.simulation_movement_tracker.decodeGunAngles

- Kind: function
- Signature: (code, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "code", 
      "pitchLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulation_movement_tracker.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### battleground.simulation_movement_tracker.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulation_movement_tracker.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battleground.simulation_movement_tracker.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulation_movement_tracker.CallbackDelayer — DECLARES_METHOD → battleground.simulation_movement_tracker.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer — DECLARES_METHOD → battleground.simulation_movement_tracker.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer — DECLARES_METHOD → battleground.simulation_movement_tracker.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer — DECLARES_METHOD → battleground.simulation_movement_tracker.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer — DECLARES_METHOD → battleground.simulation_movement_tracker.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer — DECLARES_METHOD → battleground.simulation_movement_tracker.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.simulation_movement_tracker.ShotMapData — DECLARES_METHOD → battleground.simulation_movement_tracker.ShotMapData._asdict (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData — DECLARES_METHOD → battleground.simulation_movement_tracker.ShotMapData._make (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData — DECLARES_METHOD → battleground.simulation_movement_tracker.ShotMapData._replace (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.ShotMapData.dataID (Runtime property descriptor)
- battleground.simulation_movement_tracker.ShotMapData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.ShotMapData.lastDuration (Runtime property descriptor)
- battleground.simulation_movement_tracker.ShotMapData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementData._asdict (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementData._make (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementData._replace (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.SimulationMovementData.direction (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.SimulationMovementData.duration (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.SimulationMovementData.gunPitch (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.SimulationMovementData.position (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.SimulationMovementData.trackState (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData — DECLARES_PROPERTY → battleground.simulation_movement_tracker.SimulationMovementData.turretYaw (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__getGunAngles (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__tick (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.clearSnapshot (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.create (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.destroy (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.getData (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.getSnapshot (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.saveSnapshot (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.setPendingShotID (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.start (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — DECLARES_METHOD → battleground.simulation_movement_tracker.SimulationMovementTracker.stop (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.simulation_movement_tracker.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulation_movement_tracker — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.simulation_movement_tracker — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battleground.simulation_movement_tracker — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.simulation_movement_tracker — IMPORTS → itertools (Runtime module namespace reference)
- battleground.simulation_movement_tracker — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:44Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 46 relationships.
