# Sector runtime API

- Module: Sector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:06Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### Sector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BORDER_VISUALISATION_DASH_DIMENSIONS", 
    "BORDER_VISUALISATION_GAP_LENGTH", 
    "BigWorld", 
    "ID_IN_PLAYER_GROUP_TO_MAP_ACTIVITY_LEAD_TIME", 
    "LOG_DEBUG", 
    "MapActivities", 
    "Math", 
    "SECTOR_LOCATION_TO_MAP_ACTIVITY", 
    "SECTOR_STATE", 
    "Sector", 
    "absolute_import", 
    "g_replayEvents", 
    "items", 
    "partial"
  ]
}

### Sector.BORDER_VISUALISATION_GAP_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Sector.LOG_DEBUG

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

### Sector.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### Sector.Sector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Sector__cancelCallback", 
    "_Sector__explosionFinished", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "setSectorBombing", 
    "set_lengthX", 
    "set_lengthZ", 
    "set_state", 
    "showBomb", 
    "startSectorBombingMapActivities"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Sector.Sector._Sector__cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector._Sector__explosionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.setSectorBombing

- Kind: method
- Signature: (self, position, dir_, effectsIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "dir_", 
      "effectsIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.set_lengthX

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.set_lengthZ

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.set_state

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.showBomb

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.Sector.startSectorBombingMapActivities

- Kind: method
- Signature: (self, actualTargetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actualTargetTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Sector.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Sector.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### Sector.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Sector.Sector — DECLARES_METHOD → Sector.Sector._Sector__cancelCallback (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector._Sector__explosionFinished (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.onEnterWorld (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.onLeaveWorld (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.setSectorBombing (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.set_lengthX (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.set_lengthZ (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.set_state (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.showBomb (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.startSectorBombingMapActivities (Runtime class dictionary)
- Sector.Sector — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Sector.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- Sector — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- Sector — IMPORTS → BigWorld (Runtime module namespace reference)
- Sector — IMPORTS → MapActivities (Runtime module namespace reference)
- Sector — IMPORTS → Math (Runtime module namespace reference)
- Sector — IMPORTS → items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:06Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
